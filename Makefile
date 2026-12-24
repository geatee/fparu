NAME = fparu
VERSION = 0.1.0
TARBALL = v$(VERSION).tar.gz

.PHONY: dist rpm srpm clean

dist:
	tar --transform 's,^,$(NAME)-v$(VERSION)/,' -czf $(TARBALL) \
		fparu fparu.1 fparu.spec LICENSE Makefile README.md

srpm: dist
	rpmbuild -bs --define "_sourcedir $(CURDIR)" --define "_srcrpmdir $(CURDIR)" \
		$(NAME).spec

rpm: dist
	rpmbuild -bb --define "_sourcedir $(CURDIR)" --define "_rpmdir $(CURDIR)" \
		$(NAME).spec

clean:
	rm -f $(TARBALL) $(NAME)-$(VERSION)-*.src.rpm v$(VERSION).tar.gz
	rm -rf noarch
